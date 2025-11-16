# README

## Docker

docker is straight forward and works on first try

## Podman

this is still in progress have not gotten it working

follow https://www.redhat.com/en/blog/podman-docker-compose for more info.

if older version of podman 3.* 

follow

https://github.com/containers/dnsname/blob/main/README_PODMAN.md

If needed run the podman socket

```bash
systemctl --user start podman.socket
systemctl --user enable podman.socket
```
 check its running

```bash
ls -l /run/podman.sock
or
sudo curl -H "Content-Type: application/json" --unix-socket /var/run/docker.sock http://localhost/_ping
```

```bash
~/Scratch/dagster-multi-deployment 
❯ systemctl --user start podman.socket

~/Scratch/dagster-multi-deployment 
❯ systemctl --user status podman.socket
● podman.socket - Podman API Socket
     Loaded: loaded (/usr/lib/systemd/user/podman.socket; enabled; vendor preset: enabled)
     Active: active (listening) since Sun 2025-11-16 22:45:30 AEDT; 5s ago
   Triggers: ● podman.service
       Docs: man:podman-system-service(1)
     Listen: /run/user/1000/podman/podman.sock (Stream)
     CGroup: /user.slice/user-1000.slice/user@1000.service/app.slice/podman.socket
```

use the Listen address for the sock mount point 

run 

```bash
podman-compose up
```

## fixes

to fix v1.0.0 issues run the `cni-fix.sh`, see [podman cni fix](https://www.michaelmcculley.com/updating-cni-plugins-for-podman-a-step-by-step-guide/)


```bash
sudo apt install podman-docker
```

and install the following

- https://github.com/containers/netavark
- https://github.com/containers/aardvark-dns
- https://passt.top/passt/
- https://github.com/containers/gvisor-tap-vsock
- https://gitlab.com/virtio-fs/virtiofsd

move the related binaries to `/usr/libexec/podman/`


```bash
podman run \
     --rm \
     --network dagster_network \
     -v /run/user/1000/podman/podman.sock:/var/run/docker.sock \
     -v /tmp/io_manager_storage:/tmp/io_manager_storage \
     -e DAGSTER_POSTGRES_USER \  
     -e DAGSTER_POSTGRES_PASSWORD \
     -e DAGSTER_POSTGRES_DB \  
     localhost/code_location_1_image:latest \
     sh -c "apt update && apt install -y iputils-ping && ping postgres_service && ping postgres_service"
```
