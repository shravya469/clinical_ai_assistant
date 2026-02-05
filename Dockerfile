#1.python base image
FROM python:3.10-slim

#2.set the working directory inside the container
WORKDIR/app

#3.Install system dependencies for PDF processing and networking
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    && rm -rf /var/lib/apt/lists/*

#4.copy your requirements file first 
COPY requirements.txt .

#5.Install all python lib
RUN pip install --no-cache-dir -r requiremens.text
#6.coping app code and clinical_db folder
COPY . .
#7.Expose the port Streamlit uses
EXPOSE 8501

#set environment variables to ensure streamlit runs smoothly in a container
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

#9.The command to run app
ENTRYPOINT["streamlit","run","app.py"]

