# syntax=docker/dockerfile:1
FROM rocker/rstudio:4.6.2

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    ca-certificates \
    libcurl4-openssl-dev \
    libssl-dev \
    libuv1-dev \
    libxml2-dev \
    libglpk-dev \
    libproj-dev \
    libudunits2-dev \
    libgdal-dev \
    libgeos-dev \
    libspatialite-dev \
    libcairo2-dev \
    libxt-dev \
    libmagick++-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libtiff5-dev \
    libpng-dev \
    libjpeg-dev \
    libicu-dev \
    libfftw3-dev \
    libfontconfig1-dev \
    libfreetype6-dev \
    zlib1g-dev \
    libbz2-dev \
    liblzma-dev \
    libpcre2-dev \
    cmake \
    gdal-bin \
    fonts-dejavu \
    fontconfig \
    default-jdk \
    && R CMD javareconf \
    && rm -rf /var/lib/apt/lists/*

ENV BIOCONDUCTOR_VERSION=3.24

# Keep bootstrap packages cached when renv.lock changes.
RUN Rscript -e 'options(repos = c(CRAN = "https://cloud.r-project.org")); \
    install.packages(c("remotes", "BiocManager")); \
    remotes::install_version("renv", version = "1.3.1", upgrade = "never"); \
    BiocManager::install(version = Sys.getenv("BIOCONDUCTOR_VERSION"), ask = FALSE, update = FALSE)'

# Preinstall xgboost for BayesSpace. The restore can still apply a locked version.
RUN Rscript -e 'install.packages("xgboost", repos = c("https://dmlc.r-universe.dev", "https://cloud.r-project.org"))'

# Preinstall cpp11 >= 0.6.0 for R 4.6.2 arm64 compatibility (fixes ATTRIB macro)
RUN Rscript -e 'install.packages("cpp11", repos = "https://cloud.r-project.org")'

COPY renv.lock ./

ARG NCPUS=4
ARG RENV_PATHS_CACHE=/tmp/renv-cache
RUN --mount=type=cache,id=renv,target=${RENV_PATHS_CACHE} \
    RENV_PATHS_CACHE="${RENV_PATHS_CACHE}" \
    RENV_CONFIG_CACHE_SYMLINKS=FALSE \
    RENV_CONFIG_INSTALL_JOBS="${NCPUS}" \
    RENV_DOWNLOAD_FILE_METHOD=libcurl \
    RENV_CONFIG_PAK_ENABLED=FALSE \
    Rscript -e 'renv::restore(exclude = "renv")'

RUN Rscript -e 'renv::install("bdsc-tds/SPLIT")'

EXPOSE 8787

CMD ["/init"]
