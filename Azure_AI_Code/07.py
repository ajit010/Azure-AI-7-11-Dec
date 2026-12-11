## Read Model of Document Intelligence Implementation via Python

from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.ai.documentintelligence.models import AnalyzeResult

endpoint = "https://ajit-doc-intell100.cognitiveservices.azure.com/"
api_key = ""

document_url="https://strragdemo22.blob.core.windows.net/docs/IT_Support_Admin_Manual.pdf"

client = DocumentIntelligenceClient(endpoint=endpoint, credential=AzureKeyCredential(api_key))

response = client.begin_analyze_document("prebuilt-read", AnalyzeDocumentRequest(url_source=document_url))

result : AnalyzeResult = response.result()

for index, para in enumerate(result.paragraphs):
    print(f"Paragraph {index + 1}: {para.content}")