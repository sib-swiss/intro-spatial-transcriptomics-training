FROM rocker/rstudio:4.6.2

# Script for to set up multiple users
# COPY batch_user_creation.sh /rocker_scripts/experimental/batch_user_creation.sh

# CMD [ "sh", "-c", "/rocker_scripts/experimental/batch_user_creation.sh && /init" ]

# Install system dependencies required for R packages
# Use faster mirror and --no-install-recommends to reduce size/time
RUN sed -i 's|http://archive.ubuntu.com|http://mirrors.edge.kernel.org|g' /etc/apt/sources.list && \
    sed -i 's|http://security.ubuntu.com|http://mirrors.edge.kernel.org|g' /etc/apt/sources.list && \
    sed -i 's|http://archive.ubuntu.com|http://mirrors.edge.kernel.org|g' /etc/apt/sources.list.d/*.list 2>/dev/null || true && \
    sed -i 's|http://security.ubuntu.com|http://mirrors.edge.kernel.org|g' /etc/apt/sources.list.d/*.list 2>/dev/null || true && \
    apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    openssh-client \
    curl \
    ca-certificates \
    tar \
    gzip \
    libxt6 \
    libgl1 \
    libcurl4-openssl-dev \
    libssl-dev \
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
    libabsl-dev \
    libfftw3-dev \
    libfontconfig1-dev \
    libfreetype6-dev \
    zlib1g-dev \
    libbz2-dev \
    liblzma-dev \
    libpcre2-dev \
    tree \
    cmake \
    gdal-bin \
    fonts-dejavu \
    fontconfig \
    default-jdk \
    r-cran-rjava \
    && R CMD javareconf \
    && rm -rf /var/lib/apt/lists/*

COPY renv.lock ./

ARG RENV_PATHS_CACHE=/tmp/renv-cache
ARG NCPUS=8
ENV RENV_INSTALL_THREADS=${NCPUS}
ENV RENV_DOWNLOAD_FILE_METHOD=libcurl
ENV RENV_CONFIG_PAK_ENABLED=FALSE
ENV BIOCONDUCTOR_VERSION=3.24
ENV RENV_PATHS_CACHE=${RENV_PATHS_CACHE}


RUN Rscript -e 'install.packages("remotes", repos="https://cloud.r-project.org")'
RUN Rscript -e 'remotes::install_version("renv", version = "1.3.1", repos="https://cloud.r-project.org")'

# Install BiocManager and set up Bioconductor repos
RUN Rscript -e 'install.packages("BiocManager", repos="https://cloud.r-project.org")'
RUN Rscript -e 'BiocManager::install(version = "3.24", ask = FALSE)'

# install xgboost first (required by BayesSpace)
RUN Rscript -e 'install.packages("xgboost", repos = c("https://dmlc.r-universe.dev", "https://cloud.r-project.org"))'

# restore everything except renv and xgboost
RUN --mount=type=cache,id=renv,target=/tmp/renv-cache \
    Rscript -e 'renv::restore(exclude = "renv")'

EXPOSE 8787

CMD ["/init"]