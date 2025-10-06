FROM python:3.12-slim

COPY requirements.txt /requirements.txt

RUN python3 -m venv /venv && \
    . /venv/bin/activate && \
    python3 -m pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org -r /requirements.txt && \
    python3 -m pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org pytest && \
    # make an entrypoint file for the venv
    echo '#!/bin/bash\n\
    source /venv/bin/activate\n\
    exec "$@"\n'\
    >> /entrypoint && \
    chmod +755 /entrypoint

ENTRYPOINT [ "/entrypoint"]
