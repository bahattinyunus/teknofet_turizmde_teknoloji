# Gezginİz Backend API

Bu klasör, Gezginİz projesinin sunucu tarafı kodlarını içerir. Python ve FastAPI kullanılarak geliştirilmiştir.

## Kurulum

1.  Python 3.8 veya üzeri bir sürümün yüklü olduğundan emin olun.
2.  Sanal ortam oluşturun:
    ```bash
    python -m venv venv
    ```
3.  Sanal ortamı aktif edin:
    *   Windows: `.\venv\Scripts\activate`
    *   Linux/Mac: `source venv/bin/activate`
4.  Bağımlılıkları yükleyin:
    ```bash
    pip install -r requirements.txt
    ```

## Çalıştırma

Uygulamayı başlatmak için:

```bash
uvicorn main:app --reload
```

Tarayıcınızda `http://127.0.0.1:8000` adresine giderek API'ye erişebilirsiniz.
Swagger dokümantasyonu için: `http://127.0.0.1:8000/docs`
