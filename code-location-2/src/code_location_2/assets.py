import typing as tp

import dagster as dg
import requests


@dg.asset
def request_asset(context: dg.AssetExecutionContext) -> dg.MaterializeResult:
    results = tp.cast(
        requests.Response,
        requests.get(
            "https://api.dictionaryapi.dev/api/v2/entries/en/hello",
        ),
    )
    results.raise_for_status()
    context.log.info("results context")
    contents = results.json()
    return dg.MaterializeResult(
        value=contents, metadata={"contents": dg.MetadataValue.json(contents)}
    )
