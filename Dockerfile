FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm
# FROM mcr.microsoft.com/devcontainers/python:3.11-bookworm
ENV PYTHONUNBUFFERED=1
ARG USER=vscode
ARG NODE_VERSION=22

# [Optional] If your requirements rarely change, uncomment this section to add them to the image.
# COPY requirements.txt /tmp/pip-tmp/
# RUN pip3 --disable-pip-version-check --no-cache-dir install -r /tmp/pip-tmp/requirements.txt \
#    && rm -rf /tmp/pip-tmp

# [Optional] Uncomment this section to install additional OS packages.
# RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
#     && apt-get -y install --no-install-recommends curl iputils-ping build-essential libssl-dev

# # Install nvm
# RUN curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash

# # set env for node
# ENV NVM_DIR=/root/.nvm

# # install node
# RUN bash -c "source $NVM_DIR/nvm.sh && nvm install $NODE_VERSION"

# # set ENTRYPOINT for reloading nvm-environment
# ENTRYPOINT ["bash", "-c", "source $NVM_DIR/nvm.sh && exec \"$@\"", "--"]

ARG USER=vscode
