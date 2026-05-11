FROM python:3.9-slim

RUN pip install python-dotenv
WORKDIR /kartava
COPY . /kartava/

CMD ["/bin/bash"]