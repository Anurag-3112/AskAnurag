import { useState } from "react";
import ReactMarkdown from "react-markdown";
import { AlertCircle, Check, Copy, Sparkles } from "lucide-react";
import SourceCard from "./SourceCard";

function Message({ message, developerMode = false }) {
  const isUser = message.role === "user";
  const [copied, setCopied] = useState(false);

  const copyMessage = async () => {
    try {
      await navigator.clipboard.writeText(message.content);
      setCopied(true);
      setTimeout(() => {
        setCopied(false);
      }, 2000);
    } catch (err) {
      console.error(err);
    }
  };

  if (isUser) {
    return (
      <article className="message user-message">
        <div className="user-bubble">
          <div className="user-bubble-text">{message.content}</div>
          {message.timestamp && (
            <span className="user-time">{message.timestamp}</span>
          )}
        </div>
      </article>
    );
  }

  return (
    <article
      className={`message ai-message ${message.error ? "error-message" : ""}`}
    >
      <div className="ai-row">
        <span
          className={`assistant-avatar ${message.error ? "error" : ""}`}
          aria-hidden="true"
        >
          {message.error ? (
            <AlertCircle size={15} />
          ) : (
            <Sparkles size={15} />
          )}
        </span>

        <div className="ai-body">
          <header className="message-header">
            <div className="message-author">
              {message.error ? "Request Error" : "AskAnurag"}
            </div>

            <div className="message-meta">
              {message.timestamp && (
                <span className="message-time">{message.timestamp}</span>
              )}

              <button
                type="button"
                className="copy-button"
                onClick={copyMessage}
                title="Copy response"
                aria-label="Copy response"
              >
                {copied ? (
                  <>
                    <Check size={13} aria-hidden="true" />
                    <span>Copied</span>
                  </>
                ) : (
                  <>
                    <Copy size={13} aria-hidden="true" />
                    <span>Copy</span>
                  </>
                )}
              </button>
            </div>
          </header>

          <div className="message-content">
            <ReactMarkdown
              components={{
                pre({ children, ...props }) {
                  return (
                    <pre className="code-block" tabIndex={0} {...props}>
                      {children}
                    </pre>
                  );
                },
                code({ className, children, ...props }) {
                  const isBlock =
                    Boolean(className) || String(children).includes("\n");

                  if (!isBlock) {
                    return (
                      <code className="inline-code" {...props}>
                        {children}
                      </code>
                    );
                  }

                  return (
                    <code className={className} {...props}>
                      {children}
                    </code>
                  );
                },
              }}
            >
              {message.content}
            </ReactMarkdown>
          </div>

          {message.sources && message.sources.length > 0 && (
            <div
              className={
                developerMode
                  ? "source-list"
                  : "source-list source-list--compact"
              }
            >
              <h4 className="source-title">Sources</h4>

              <div
                className={
                  developerMode
                    ? "source-items"
                    : "source-items source-items--compact"
                }
              >
                {message.sources.map((source, index) => (
                  <SourceCard
                    key={`${source.source}-${index}`}
                    source={source}
                    compact={!developerMode}
                  />
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </article>
  );
}

export default Message;
