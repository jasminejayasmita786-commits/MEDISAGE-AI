from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from app.common.logger import get_logger
from app.common.custom_exception import CustomException
from app.components.vector_store import load_vector_store
from app.components.llm import load_llm


logger = get_logger(__name__)

CUSTOM_P = """
Answer the following medical questions in 2-3 lines maximum using only the information provided in the context.

Context:
{context}

Question:
{question}
"""

def set_custom_prompt():
    return PromptTemplate(
        template=CUSTOM_P,
        input_variables=["context","question"]
    )

def create_qa_chain():
    try:
        logger.info("loading vectorstore for ur context")
        db = load_vector_store()
        if db is None:
            raise CustomException("vectorstore not present")

        llm = load_llm()
        if llm is None:
            raise CustomException("LLm not loaded...")

        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=db.as_retriever(search_kwargs={"k": 1}),
            chain_type_kwargs={'prompt': set_custom_prompt()}
        )
        logger.info("Succesfully created the qa chain")
        return qa_chain
    except Exception as e:
        error_message = CustomException("Failed to create QA chain", e)
        logger.error(str(error_message))
        return None