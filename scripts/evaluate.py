import bot
from colorama import Fore, Style

TEST_QUESTIONS = [
    "How do I create a new course?",
    "Can instructors see the finance tab?",
    "How do I setup my custom domain?",
    "What is the difference between Schedule and Availability?",
    "How do I get a refund for a student?"
]

def run_evaluation():
    print(f"{Fore.CYAN}--- RAG Quality Evaluation ---{Style.RESET_ALL}")
    print("Loading vector store...")
    store = bot.load_store()
    if not store: return

    print(f"\n{Fore.GREEN}Running {len(TEST_QUESTIONS)} Test Cases...{Style.RESET_ALL}\n")

    for q in TEST_QUESTIONS:
        print(f"{Fore.YELLOW}Question:{Style.RESET_ALL} {q}")
        
        # Retrieve
        results = bot.retrieve(q, store, top_k=2)
        
        # Display Results
        print(f"{Fore.BLUE}Retrieved Context:{Style.RESET_ALL}")
        if not results:
            print(" - No results found.")
        else:
            for score, chunk in results:
                print(f" - [{score:.2f}] {chunk['title']}")
                # Optional: Print snippet
                # print(f"   Snippet: {chunk['content'][:100]}...")
        
        print("-" * 50)

if __name__ == "__main__":
    run_evaluation()
