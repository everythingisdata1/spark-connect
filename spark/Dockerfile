FROM spark:4.0.1-java21-python3
USER root
ARG SPARK_VERSION=4.0.1
ARG HADOOP_VERSION=2.13
# Install Python Dependencies
COPY ./requirements.txt /opt/   
RUN pip install -r /opt/requirements.txt

# Install required jars
RUN wget https://repo1.maven.org/maven2/org/apache/spark/spark-connect_${HADOOP_VERSION}/${SPARK_VERSION}/spark-connect_${HADOOP_VERSION}-${SPARK_VERSION}.jar -P /opt/spark/jars/

USER spark
