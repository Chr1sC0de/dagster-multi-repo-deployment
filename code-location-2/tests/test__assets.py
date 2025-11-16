import dagster as dg

from code_location_2.assets import request_asset


def test__request_asset():
    request_asset(dg.build_asset_context())
