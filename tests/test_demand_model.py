"""test_demand_model.py

Unit tests for the synthetic household demand model.
"""

import numpy as np
import pandas as pd
import pytest
from demand_model import create_household_demand


def test_create_household_demand_length():
  """Test that the generated demand dataframe matches the input timestamp length."""
  timestamps = pd.date_range(start="2022-01-01", periods=72, freq="h")
  df_demand = create_household_demand(timestamps, daily_energy=8.0)

  assert len(df_demand) == len(
      timestamps
  ), "Demand dataframe length must match input timestamps."
  assert "timestamp" in df_demand.columns
  assert "demand_kWh" in df_demand.columns


def test_create_household_demand_values():
  """Test that demand values are non-negative and scale to target daily energy."""
  timestamps = pd.date_range(start="2022-01-01", periods=48, freq="h")
  target_daily = 8.0
  df_demand = create_household_demand(timestamps, daily_energy=target_daily)

  # Check for non-negative values
  assert (df_demand["demand_kWh"] >= 0).all(), "Found negative demand values."

  # Check daily energy sum for a full 24-hour period
  df_indexed = df_demand.set_index("timestamp")
  day1_energy = df_indexed["demand_kWh"].iloc[:24].sum()

  assert (
      pytest.approx(day1_energy, rel=1e-3) == target_daily
  ), f"Expected daily energy of {target_daily} kWh, got {day1_energy:.3f} kWh."