# Use an official Python runtime as a parent image
#FROM python:3.13.11-slim
# Set the working directory in the container
#RUN pip install pandas pyarrow 
# Copy the current directory contents into the container at /code
#WORKDIR /code
# COPY pipeline.py 
#COPY pipeline.py .
#ENTRYPOINT ["bash"]
#ENTRYPOINT ["python", "pipeline.py"]

FROM python:3.13.11-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/
WORKDIR /code
ENV PATH="/code/.venv/bin:$PATH"
COPY pyproject.toml .python-version uv.lock ./
# Install dependencies and are the same ones we have on the file 
# python environment will be exactly the same in both places which is good for reproducability
RUN uv sync --locked 
COPY pipeline.py .
ENTRYPOINT ["python", "pipeline.py"]


# to create a postgres container
#docker run -it --rm \
#-e POSTGRES_USER="root" \
#-e POSTGRES_PASSWORD="root" \
#-e POSTGRES_DB="ny_taxi" \ 
#-v ny_taxi_postgres_data:/var/lib/postgresql \
#-p 5432:5432 \
#postgres:18

# to conect to the database
# pgcli -h localhosr -p 5432 -u root -d ny_taxi 
