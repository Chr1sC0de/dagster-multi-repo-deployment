import dagster as dg

from code_location_2.assets import request_asset

definitions = dg.Definitions(assets=[request_asset])
