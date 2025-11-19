from fastapi import FastAPI, File, UploadFile, Form
from pydantic import BaseModel
from typing import Optional
import PyPDF2
import time

# Assuming df1 and other functions are defined elsewhere
# df = df1

app = FastAPI()

class Item(BaseModel):
    start: int
    end: int

def pdf_to_text(file):
    pdf_reader = PyPDF2.PdfReader(file.file)
    full_text = ''
    for page in pdf_reader.pages:
        text = page.extract_text()
        lines = text.split('\n')
        for i in range(len(lines) - 1):
            clean_line = lines[i].rstrip()
            if clean_line.endswith('-'):
                full_text += clean_line[:-1]
            else:
                full_text += clean_line + ' '
        full_text += lines[-1].rstrip() + ' '
    return full_text.strip()

@app.get("/")
def read_root():
    return '''
    <html>
    <head>
        <title>Demo </title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
            }}
            h1 {{
                color: #333;
            }}
            .upload-form {{
                margin-bottom: 20px;
            }}
            .upload-form input[type=file] {{
                margin-right: 10px;
            }}
            .result {{
                margin-top: 20px;
            }}
        </style>
    </head>
    <body>
        <h1>Resume Information Extractor</h1>
        <form class="upload-form" method="POST" enctype="multipart/form-data">
            <input type="file" name="file" accept=".pdf">
            <br><br>
            <label for="start">Enter the start of the range (1-1000):</label>
            <input type="number" id="start" name="start" min="1" max="1000" required>
            <br><br>
            <label for="end">Enter the end of the range (1-1000):</label>
            <input type="number" id="end" name="end" min="1" max="1000" required>
            <br><br>
            <input type="submit" value="Upload">
        </form>
        <p>Choose a PDF file to upload.</p>
    </body>
    </html>
    '''

@app.post("/")
async def create_item(file: UploadFile = File(...), start: int = Form(...), end: int = Form(...)):
    if file.filename != '':
        start_time = time.time()
        text = pdf_to_text(file)
        # text = clean_html(text) # You need to define clean_html and clean_string functions
        # text = clean_string(text)
        # df2 = inference(text, model, df) # You need to define the inference function and model
        print("Start of range:", start)
        print("End of range:", end)
        end_time = time.time()
        print("The total time of execution is:", (end_time - start_time) * 1000, "ms")
        return '''
          <html>
          <head>
            <title>Results</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    margin: 25px;
                    background-color: white;
                }}
                h1 {{
                    color: #333;
                    text-align: center;
                    font-weight: bold;
                }}
            </style>
          </head>
          <body>
              <h1>Results</h1>
              <p>Start of range: {}</p>
              <p>End of range: {}</p>
          </body>
          </html>
          '''.format(start, end)
    else:
        return 'No file uploaded. Try again.'

# if __name__ == '__main__':
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8084)
