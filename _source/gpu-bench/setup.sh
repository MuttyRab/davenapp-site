#!/bin/bash
# Ubuntu 22.04/24.04 with an NVIDIA driver (535 or newer). Installs Blender 5.3.1 as a Python module into ./venv; nothing else is changed.
set -e; cd "$(dirname "$0")"
if [ "$(id -u)" = 0 ] && command -v apt-get >/dev/null; then apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq curl ca-certificates libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6 libgl1 libegl1 libgomp1 >/dev/null; fi
command -v uv >/dev/null || python3 -m pip install -q uv 2>/dev/null || python3 -m pip install -q --break-system-packages uv
uv venv -q --python 3.13 venv
uv pip install -q --python venv/bin/python bpy==5.3.1 numpy==2.5.3 opencv-python-headless==5.1.0.95 pillow
venv/bin/python unpack.py
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv || echo "no NVIDIA card visible"
ldconfig -p | grep -q libnvoptix || echo "libnvoptix is not in this container: restart it with NVIDIA_DRIVER_CAPABILITIES=all, or use --device CUDA"
venv/bin/python - <<'P'
import bpy
p=bpy.context.preferences.addons['cycles'].preferences
for k in('OPTIX','CUDA'):
    p.compute_device_type=k;p.get_devices();print(k,[d.name for d in p.devices if d.type==k])
print('Blender',bpy.app.version_string)
P
