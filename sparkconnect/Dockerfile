############################
# Builder stage
############################
FROM eclipse-temurin:17 AS builder

ENV SPARK_VERSION=4.1.0
ENV SPARK_HOME=/opt/spark
ENV SPARK_TGZ_URL=https://dlcdn.apache.org/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}.tgz

ENV MAVEN_VERSION=3.9.12
ENV MAVEN_HOME=/opt/maven
ENV PATH=${MAVEN_HOME}/bin:${PATH}

WORKDIR /opt

# Base tools
RUN apt-get update && \
    apt-get install -y \
      curl \
      tar \
      bash \
      patch \
      gettext-base \
      gnupg2 \
      tini \
      libc6 \
      libpam-modules \
      krb5-user \
      libnss3 \
      procps \
      net-tools \
      gosu \
      libnss-wrapper && \
    rm -rf /var/lib/apt/lists/*

# -------------------------
# Install Maven FIRST
# -------------------------
RUN set -eux; \
    curl -fL --retry 5 --retry-delay 5 \
      --connect-timeout 20 \
      https://dlcdn.apache.org/maven/maven-3/${MAVEN_VERSION}/binaries/apache-maven-${MAVEN_VERSION}-bin.tar.gz \
      -o /tmp/maven.tgz; \
    tar -xzf /tmp/maven.tgz -C /opt; \
    ln -s /opt/apache-maven-${MAVEN_VERSION} ${MAVEN_HOME}; \
    rm -f /tmp/maven.tgz; \
    mvn -version

# -------------------------
# Download Spark source
# -------------------------
RUN set -eux; \
    mkdir -p ${SPARK_HOME}; \
    curl -fL --retry 5 --retry-delay 5 \
      --connect-timeout 20 \
      "${SPARK_TGZ_URL}" \
      -o /tmp/spark.tgz; \
    tar -xzf /tmp/spark.tgz --strip-components=1 -C ${SPARK_HOME}; \
    rm -f /tmp/spark.tgz

WORKDIR ${SPARK_HOME}

# -------------------------
# Build Spark distribution
# -------------------------
RUN ./dev/make-distribution.sh \
      --name spark-mtls \
      -Pconnect \
      -Pkubernetes \
      -Phadoop-3 \
      -Phadoop-cloud \
      -Pparquet-provided \
      -Phive

############################
# Runtime stage
############################
FROM python:3.10.14-slim-bookworm

ARG spark_uid=185
ENV SPARK_HOME=/opt/spark

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      openjdk-17-jre \
      tini \
      procps \
      gettext-base \
      curl && \
    rm -rf /var/lib/apt/lists/*

# Spark user
RUN groupadd --system --gid=${spark_uid} spark && \
    useradd --system --uid=${spark_uid} --gid=spark spark

# Copy Spark distribution
COPY --from=builder /opt/spark/dist/ ${SPARK_HOME}/

RUN chown -R spark:spark ${SPARK_HOME}

# Spark K8s entrypoint scripts
RUN cp ${SPARK_HOME}/kubernetes/dockerfiles/spark/entrypoint.sh /opt/entrypoint.sh && \
    chmod +x /opt/entrypoint.sh && \
    cp ${SPARK_HOME}/kubernetes/dockerfiles/spark/decom.sh /opt/decom.sh && \
    chmod +x /opt/decom.sh

WORKDIR /opt

# Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT ["/opt/entrypoint.sh"]
USER spark
