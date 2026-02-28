import boto3
import os
import json
from dotenv import load_dotenv

load_dotenv()

class BedrockCopilot:
    def __init__(self):
        self.client = boto3.client("bedrock-runtime", region_name=os.getenv("REGION"))
        self.bedrock_agent = boto3.client("bedrock-agent-runtime", region_name=os.getenv("REGION"))
        self.model_id = os.getenv("MODEL_ID")
        #self.kb_id = os.getenv("KNOWLEDGE_BASE_ID")

    def invoke_model(self, prompt: str, system: str = None, max_tokens: int = 1000):
        messages = [{"role": "user", "content": [{"text": prompt}]}]
        body = {
            "messages": messages,
            "inferenceConfig": {
                "maxTokens": max_tokens,
                "temperature": 0.7
            }
        }
        if system:
            body["system"] = [{"text": system}]

        response = self.client.invoke_model(
            modelId=self.model_id,
            body=json.dumps(body)
        )
        result = json.loads(response["body"].read())
        return result["output"]["message"]["content"][0]["text"]


    def summarize_document(self, document_text: str):
        prompt = f"""Summarize the following document clearly and concisely.
        Extract key points, main findings, and any action items.
        
        Document:{document_text}
        """
        return self.invoke_model(prompt, system="You are a document summarization expert.")
    

    def answer_question(self, question: str, document_text: str = None):
        if document_text:
            prompt = f"""Answer the question based only on the document below.
            If the answer is not in the document, say "I don't have enough information."
            
            Document:{document_text}
            Question: {question}
            """
        else:
            prompt = question
            
        return self.invoke_model(prompt, system="You are a helpful AI assistant.")

    # def answer_question(self, question: str):
    #     # Uses Bedrock Knowledge Base for RAG
    #     response = self.bedrock_agent.retrieve_and_generate(
    #         input={"text": question},
    #         retrieveAndGenerateConfiguration={
    #             "type": "KNOWLEDGE_BASE",
    #             "knowledgeBaseConfiguration": {
    #                 "knowledgeBaseId": self.kb_id,
    #                 "modelArn": f"arn:aws:bedrock:us-east-1::foundation-model/{self.model_id}"
    #             }
    #         }
    #     )
    #     return response["output"]["text"]