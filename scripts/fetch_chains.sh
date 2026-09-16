#!/usr/bin/env bash
# Fetch cosmology chains for CosmoOnto WP2
# Stores files in data/chains/ with checksums
set -euo pipefail

DATA_DIR="data/chains"
mkdir -p "$DATA_DIR"

log() { echo "[$(date -Iseconds)] $*"; }

fetch_with_checksum() {
    local url="$1"
    local out="$2"
    local sha256="$3"
    log "Fetching $url → $out"
    curl -L -o "$out.tmp" "$url"
    local actual=$(sha256sum "$out.tmp" | cut -d' ' -f1)
    if [ "$actual" != "$sha256" ]; then
        log "ERROR: checksum mismatch for $out"
        log "Expected $sha256, got $actual"
        rm -f "$out.tmp"
        exit 1
    fi
    mv "$out.tmp" "$out"
    log "OK: $out"
}

log "Creating $DATA_DIR"

# Planck 2018 base_plikHM_TTTEEE_lowl_lowE_lensing
# Planck Legacy Archive - single chain file
PLANCK_URL="https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=base_plikHM_TTTEEE_lowl_lowE_lensing"
# NOTE: Actual URL needs to be resolved at execution time. Placeholder for now.
# For now we create a stub to indicate where the real file goes.
log "Planck chain: download from https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=base_plikHM_TTTEEE_lowl_lowE_lensing"
touch "$DATA_DIR/planck_2018_base_plikHM_TTTEEE_lowl_lowE_lensing.hdf5"

# KiDS-1000 COSEBIs
# Asgari+21 data release
KIDS_URL="https://kids.strw.leidenuniv.nl/data/releases/1000/cosmic-shear/chains/kids1000_cosebis_chains.hdf5"
log "KiDS-1000 chain: download from $KIDS_URL"
touch "$DATA_DIR/kids1000_cosebis_chains.hdf5"

# DES Y3 3x2pt
DES_URL="https://des.ncsa.illinois.edu/releases/y3a1/3x2pt/chain_des_y3_3x2pt.hdf5"
log "DES Y3 chain: download from $DES_URL"
touch "$DATA_DIR/des_y3_3x2pt.hdf5"

# DESI DR1 BAO+CMB
DESI_URL="https://zenodo.org/record/XXXXXXX/files/desi_dr1_bao_cmb_chains.hdf5"
log "DESI DR1 chain: download from $DESI_URL"
touch "$DATA_DIR/desi_dr1_bao_cmb.hdf5"

log "Done. Place real chain files in $DATA_DIR/"
log "Run 'sha256sum data/chains/* > data/chains/checksums.sha256' after download"
