#!/bin/bash

podman run \
    -p 4000:4000 \
    -e DAGSTER_POSTGRES_DB=dagster \
    -e DAGSTER_POSTGRES_HOSTNAME=postgres_host_param \
    -e DAGSTER_POSTGRES_USER=dagster_user \
    -e DAGSTER_GRPC_TIMEOUT_SECONDS=300 \
    -e DAGSTER_CURRENT_IMAGE=docker_example_user_code_image \
    -d \
    -it \
    localhost/code_location_1:latest

