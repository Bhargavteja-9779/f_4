#!/bin/bash
# Rebuild the environment from scratch (Ubuntu/Debian, Python 3.13). CPU only.
set -e
apt-get install -y -q mmseqs2 hmmer ncbi-blast+ || (apt-get update -q && apt-get install -y -q mmseqs2 hmmer ncbi-blast+)
pip install -q torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
pip install -q -r "$(dirname "$0")/../requirements.txt"
mmseqs version; hmmsearch -h | head -2; blastp -version | head -1
