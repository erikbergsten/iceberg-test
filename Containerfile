from python:3.14-bookworm

run apt update
run apt upgrade -y

run apt install -y openjdk-17-jdk
run pip install pyspark==3.5.8

run mkdir -p /opt/spark/jars
run curl -L 'https://search.maven.org/remotecontent?filepath=org/apache/iceberg/iceberg-spark-runtime-3.5_2.12/1.10.1/iceberg-spark-runtime-3.5_2.12-1.10.1.jar' -o /opt/spark/jars/iceberg-spark-runtime-3.5_2.12-1.10.1.jar
run curl -LO 'https://repo1.maven.org/maven2/org/xerial/sqlite-jdbc/3.51.2.0/sqlite-jdbc-3.51.2.0.jar' --output-dir /opt/spark/jars
run curl -LO 'https://jitpack.io/com/github/linkedin/iceberg/iceberg-aws-bundle/v1.5.2.7/iceberg-aws-bundle-v1.5.2.7.jar' --output-dir /opt/spark/jars

workdir /work
entrypoint ["/bin/bash"]
