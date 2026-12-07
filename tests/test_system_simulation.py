
import pandas as pd
import pytest

from system_simulation import run_system_simulation


def test_run_system_simulation_with_processed_pv_csv(tmp_path):

    # Arrange: create 24 hours of synthetic PV data.
    timestamps = pd.date_range(
        start="2024-01-01 00:00:00",
        periods=24,
        freq="h",
    )

    df_pv = pd.DataFrame(
        {"P": [500.0] * 24},
        index=timestamps,
    )

    pv_path = tmp_path / "pvgis_clean.csv"

    df_pv.to_csv(pv_path, index_label="time")

    # Act: run the complete simulation.
    output = run_system_simulation(
        pv_data_path=pv_path,
        daily_demand_kwh=8.0,
        battery_capacity_kwh=5.0,
        initial_stored_energy_kwh=2.5,
        charge_efficiency=0.95,
        discharge_efficiency=0.95,
        min_soc=0.20,
        max_charge_power_kw=1.0,
        max_discharge_power_kw=1.0,
    )

    # Assert: check the returned outputs.
    assert len(output.df_balance) == 24
    assert len(output.df_battery) == 24

    assert output.df_balance.index.equals(timestamps)
    assert output.df_battery.index.equals(timestamps)

    # Check expected total energy.
    assert output.summary["total_pv_kwh"] == pytest.approx(12.0)
    assert output.summary["total_demand_kwh"] == pytest.approx(8.0)

    # Check important summary fields.
    assert "grid_import_kwh" in output.summary
    assert "grid_export_kwh" in output.summary
    assert "total_battery_losses_kwh" in output.summary
    assert "pv_self_consumption_pct" in output.summary
    assert "household_self_sufficiency_pct" in output.summary
