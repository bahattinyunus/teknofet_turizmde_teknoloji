# Python 3.9 tabanlı resmi imajı kullan
FROM python:3.9

# Çalışma dizinini ayarla
WORKDIR /code

# Gereksinimleri kopyala ve yükle
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Kaynak kodları kopyala
COPY . /code/

# Uygulamayı başlat
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
