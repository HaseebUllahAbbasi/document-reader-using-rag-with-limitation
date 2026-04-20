#!/usr/bin/env python
import sys
import warnings

from crew import PdfRag

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """

    user_input = input("Enter your question: ")

    rag_inputs = {"input": user_input}
    rag_result = str(PdfRag().rag_crew().kickoff(inputs=rag_inputs)).strip()

    if rag_result == "NO_ANSWER_FOUND_IN_DOCUMENT":
        print("No answer found in the document.")
        return

    summary_inputs = {"answer": rag_result}
    summary_result = str(PdfRag().summary_crew().kickoff(inputs=summary_inputs)).strip()

    print("Answer:\n")
    print(rag_result)
    print("\nSummary:\n")
    print(summary_result)

if __name__ == "__main__":
    run()
