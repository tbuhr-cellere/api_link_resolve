from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse, JSONResponse
import requests
from urllib.parse import unquote

app = FastAPI()

@app.get("/resolve-link")
def resolve_link(url: str = Query(...), return_content: bool = Query(False)):
    try:
        # Decode the URL if it's encoded
        decoded_url = unquote(url)

        # Make the request with redirection enabled
        response = requests.get(decoded_url, allow_redirects=True)

        # If return_content is true, return the file content
        if return_content:
            content_type = response.headers.get("Content-Type", "application/octet-stream")
            return StreamingResponse(
                iter([response.content]),
                media_type=content_type,
                headers={"Content-Disposition": "attachment; filename=downloaded_file"}
            )
        else:
            # Return the final URL after redirection
            return JSONResponse(content={"final_url": response.url})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
