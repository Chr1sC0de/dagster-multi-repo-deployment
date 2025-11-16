import dagster as dg


@dg.asset
def hello_world_asset(context: dg.AssetExecutionContext) -> dg.MaterializeResult:
    contents = "hello world"
    return dg.MaterializeResult(
        value=contents, metadata={"contents": dg.MetadataValue.json(contents)}
    )
