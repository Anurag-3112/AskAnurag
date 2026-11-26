import {
  ArrowUpRight,
  Brain,
  Code2,
  Database,
  Layers,
  Rocket,
  Sparkles,
} from "lucide-react";

const questions = [
  {
    category: "Flagship Project",
    icon: Rocket,
    text: "Tell me about ReadyBuy",
  },
  {
    category: "AI Architecture",
    icon: Brain,
    text: "How does your RAG pipeline work?",
  },
  {
    category: "Backend Stack",
    icon: Database,
    text: "What backend technologies have you worked with?",
  },
  {
    category: "System Design",
    icon: Layers,
    text: "Which project best demonstrates scalability?",
  },
  {
    category: "Generative AI",
    icon: Sparkles,
    text: "What experience do you have with Generative AI?",
  },
  {
    category: "Full-Stack",
    icon: Code2,
    text: "What are your best full-stack projects?",
  },
];

function SuggestedQuestions({ onSelect, disabled = false }) {
  return (
    <section className="welcome" aria-labelledby="welcome-heading">
      <div className="ai-badge" aria-hidden="true">
        <img src="/1.png" alt="" width={56} height={56} />
      </div>

      <h1 id="welcome-heading">
        AskAnurag
      </h1>

      <h1 id="welcome-heading">
        What would you like to know about me?
      </h1>

      <p className="welcome-text">
        Ask about my backend systems, full-stack applications, architecture
        trade-offs, Generative AI work, or academic background.
      </p>

      <div className="suggestions">
        {questions.map((question) => {
          const Icon = question.icon;
          return (
            <button
              key={question.text}
              type="button"
              className="suggestion-card"
              disabled={disabled}
              onClick={() => onSelect(question.text)}
            >
              <div className="suggestion-top">
                <span className="suggestion-icon" aria-hidden="true">
                  <Icon size={16} />
                </span>
                <span className="suggestion-category">{question.category}</span>
                <ArrowUpRight
                  size={14}
                  className="suggestion-arrow"
                  aria-hidden="true"
                />
              </div>
              <span className="suggestion-text">{question.text}</span>
            </button>
          );
        })}
      </div>
    </section>
  );
}

export default SuggestedQuestions;
