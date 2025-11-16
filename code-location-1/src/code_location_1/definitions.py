import dagster as dg

from code_location_1.assets import hello_world_asset

definitions = dg.Definitions(assets=[hello_world_asset])
