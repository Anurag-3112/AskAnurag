import { useEffect, useRef } from "react";
import { Sparkles } from "lucide-react";

import ChatInput from "./ChatInput";
import DeveloperPanel from "./DeveloperPanel";
import Message from "./Message";
import SuggestedQuestions from "./SuggestedQuestions";

function Chat({
  messages = [],
  loading = false,
  developerMode = false,
  onSend,
}) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  return (
    <div className="chat-shell">
      <div className="chat-scroll">
        <div className="chat-column">
          {messages.length === 0 ? (
            <SuggestedQuestions onSelect={onSend} disabled={loading} />
          ) : (
            <div className="messages">
              {messages.map((message) => (
                <div key={message.id} className="message-container">
                  <Message
                    message={message}
                    developerMode={developerMode}
                  />

                  {developerMode &&
                    message.role === "assistant" &&
                    message.debug && (
                      <DeveloperPanel
                        debug={message.debug}
                        sources={message.sources || []}
                      />
                    )}
                </div>
              ))}

              {loading && (
                <div className="thinking" role="status" aria-live="polite">
                  <span className="assistant-avatar thinking-avatar" aria-hidden="true">
                    <Sparkles size={15} />
                  </span>
                  <div className="thinking-body">
                    <div className="typing-indicator" aria-hidden="true">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                    <p>Searching knowledge base &amp; drafting response…</p>
                  </div>
                </div>
              )}

              <div ref={bottomRef} />
            </div>
          )}
        </div>
      </div>

      <div className="composer-dock">
        <div className="composer-inner">
          <ChatInput onSend={onSend} disabled={loading} />
          <p className="composer-disclaimer">
            Grounded in Anurag Kumar&apos;s portfolio, projects &amp; resume • Powered by FastAPI, Qdrant &amp; Gemini
          </p>
        </div>
      </div>
    </div>
  );
}

export default Chat;
