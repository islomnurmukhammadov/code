FROM python:3.15.2

WORKDIR /code
COPY . /code/
RUN chmod +x /code/entrypoint.sh
RUN pip install pipenv

COPY Pipfile Pipfile.lock ./
RUN pipenv install --system --deploy

COPY . .
EXPOSE 8000
ENTRYPOINT ["/code/entrypoint.sh"]