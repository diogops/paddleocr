from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os
import traceback

salad_machine_id = os.getenv("SALAD_MACHINE_ID", "localhost")

app = FastAPI()


@app.get("/hello")
async def hello_world():
    return {"message": "Hello World", "salad_machine_id": salad_machine_id}


@app.get("/started")
async def started():
    return {"message": "Started", "salad_machine_id": salad_machine_id}


@app.get("/ready")
async def ready():
    return {"message": "Ready", "salad_machine_id": salad_machine_id}


@app.get("/live")
async def live():
    return {"message": "Live", "salad_machine_id": salad_machine_id}


@app.get("/health")
async def health():
    return {"message": "Healthy", "salad_machine_id": salad_machine_id}


@app.get("/test")
async def test_ocr():
    """
    Test endpoint that runs PaddleOCR on a sample image.
    This demonstrates the OCR functionality with GPU support.
    """
    try:
        # Import PaddleOCR (lazy import to avoid slowing down startup)
        from paddleocr import PaddleOCR

        # Initialize PaddleOCR instance
        ocr = PaddleOCR(
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False,
            use_gpu=True,  # Enable GPU
            show_log=False  # Reduce log verbosity
        )

        # Run OCR inference on a sample image
        result = ocr.predict(
            input="https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_002.png"
        )

        # Extract text results
        ocr_results = []
        for res in result:
            # Save results to output directory
            res.save_to_img("/app/output")
            res.save_to_json("/app/output")

            # Extract text for API response
            if hasattr(res, 'json'):
                ocr_results.append(res.json)

        return JSONResponse({
            "status": "success",
            "message": "OCR test completed successfully",
            "salad_machine_id": salad_machine_id,
            "results": ocr_results,
            "output_saved_to": "/app/output"
        })

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": f"OCR test failed: {str(e)}",
                "salad_machine_id": salad_machine_id,
                "traceback": traceback.format_exc()
            }
        )
