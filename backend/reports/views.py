import os
import tempfile

from rest_framework import status
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from reports.firebase_service import list_reports, save_report_to_firestore
from reports.services import handle_report_processing


class ApiRootView(APIView):
    def get(self, request, *args, **kwargs):
        return Response(
            {
                "message": "ResQ AI API",
                "endpoints": {
                    "upload_report": "/api/upload-report/",
                    "reports": "/api/reports/",
                },
            },
            status=status.HTTP_200_OK,
        )


class UploadReportView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request, *args, **kwargs):
        image = request.FILES.get("image")
        if image is None:
            return Response({"error": "Field 'image' is required."}, status=status.HTTP_400_BAD_REQUEST)

        suffix = os.path.splitext(image.name)[1] or ".jpg"
        temp_path = ""

        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                for chunk in image.chunks():
                    temp_file.write(chunk)
                temp_path = temp_file.name

            report_data = handle_report_processing(temp_path)
            doc_id = save_report_to_firestore(report_data)

            response_payload = {
                "id": doc_id,
                "extracted_text": report_data["extracted_text"],
                "category": report_data["category"],
                "urgency_level": report_data["urgency_level"],
                "latitude": report_data["latitude"],
                "longitude": report_data["longitude"],
                "created_at": report_data["created_at"].isoformat(),
            }
            return Response(response_payload, status=status.HTTP_201_CREATED)
        except RuntimeError as exc:
            return Response({"error": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)
        except Exception:
            return Response(
                {"error": "Unexpected server error while processing report."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


class ReportListView(APIView):
    def get(self, request, *args, **kwargs):
        try:
            data = list_reports(limit=200)
            return Response({"reports": data}, status=status.HTTP_200_OK)
        except Exception:
            return Response(
                {"error": "Failed to fetch reports from Firestore."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
