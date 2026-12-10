# This dockerfile simulates a user installation that
# manually edits the FormaGPCore backend and uses it from FormaGP.

ARG JLVERSION=1.11
ARG PYVERSION=3.12
ARG BASE_IMAGE=bullseye

FROM julia:${JLVERSION}-${BASE_IMAGE} AS jl
FROM python:${PYVERSION}-${BASE_IMAGE}

COPY --from=jl /usr/local/julia /usr/local/julia
ENV PATH="/usr/local/julia/bin:${PATH}"

WORKDIR /formagp

# Copy package metadata first so the Docker cache survives unrelated source changes.
ADD ./pyproject.toml /formagp/pyproject.toml
ADD ./LICENSE /formagp/LICENSE
ADD ./README.md /formagp/README.md

RUN mkdir /formagp/formagp
ADD ./formagp/*.py /formagp/formagp/
ADD ./formagp/juliapkg.json /formagp/formagp/juliapkg.json

RUN mkdir /formagp/formagp/_cli
ADD ./formagp/_cli/*.py /formagp/formagp/_cli/

RUN mkdir /formagp/formagp/test

# Check out the exact revision selected by the frontend.
RUN git clone https://github.com/TAO-MINGYU/FormaGPCore.jl /srjl && \
    git -C /srjl checkout "$(python3 -c 'import json; print(json.load(open("formagp/juliapkg.json"))["packages"]["FormaGPCore"]["rev"])')"

# Edit the retained SymbolicRegression module to create a new function:
RUN sed -i 's/module SymbolicRegression/module SymbolicRegression\n__test_function() = 2.3/' /srjl/src/SymbolicRegression.jl

# Edit FormaGP to use the custom version of FormaGPCore:
ADD ./formagp/test/generate_dev_juliapkg.py /generate_dev_juliapkg.py
RUN python3 /generate_dev_juliapkg.py /formagp/formagp/juliapkg.json /srjl

# Install and pre-compile
RUN pip3 install --no-cache-dir . && python3 -c 'import formagp'
