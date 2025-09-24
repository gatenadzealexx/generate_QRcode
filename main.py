import qrcode
from fastapi import FastAPI
from io import BytesIO
import uvicorn
from starlette.responses import StreamingResponse


app = FastAPI()


@app.get('/generate_qr')
def generate(string : str):
    qr = qrcode.QRCode(
        box_size = 10,
        border = 10
    )

    qr.add_data(string)

    image = qr.make_image()

    d = BytesIO()
    image.save(d)
    d.seek(0)
    return StreamingResponse(d, media_type = 'img/png')


uvicorn.run(app, port=9500)








