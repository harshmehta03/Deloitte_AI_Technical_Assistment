from retriever import retrieve_answer

print("AI Technical Assistant")
print("Deloitte Graduate Hiring Assessment")
print("Candidate: Harsh Mehta")
print("------------------------------------")
print("\nAI Technical Assistant")
print("-----------------------")

while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("Exiting assistant.")
        break

    answer = retrieve_answer(question)

    print("\nAnswer:")
    print(answer)