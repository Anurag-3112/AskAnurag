import { useEffect, useRef, useState } from "react";
import { ArrowUp, Loader2 } from "lucide-react";

const MAX_CHARACTERS = 1000;

function ChatInput({ onSend, disabled }) {
  const [input, setInput] = useState("");
  const textareaRef = useRef(null);

  useEffect(() => {
    if (!textareaRef.current) return;
    textareaRef.current.style.height = "auto";
    textareaRef.current.style.height = `${textareaRef.current.scrollHeight}px`;
  }, [input]);

  const submit = () => {
    const value = input.trim();
    if (!value || disabled) return;

    onSend(value);
    setInput("");

    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      submit();
    }
  };

  const canSend = !disabled && Boolean(input.trim());

  return (
    <form
      className="chat-input"
      onSubmit={(event) => {
        event.preventDefault();
        submit();
      }}
    >
      <textarea
        ref={textareaRef}
        value={input}
        rows={1}
        maxLength={MAX_CHARACTERS}
        disabled={disabled}
        aria-label="Message AskAnurag"
        placeholder="AskAnurag about projects, architecture, skills, or experience…"
        onChange={(event) => setInput(event.target.value)}
        onKeyDown={handleKeyDown}
      />

      <div className="chat-input-footer">
        <div className="composer-hints">
          <span className="keyboard-hint">Enter to send • Shift+Enter for new line</span>
          <span className="character-count">
            {input.length}/{MAX_CHARACTERS}
          </span>
        </div>

        <button
          type="submit"
          className={canSend ? "send-button ready" : "send-button"}
          disabled={!canSend}
          aria-label="Send message"
          title="Send message"
        >
          {disabled ? (
            <Loader2 size={18} className="spinner" aria-hidden="true" />
          ) : (
            <ArrowUp size={18} aria-hidden="true" />
          )}
        </button>
      </div>
    </form>
  );
}

export default ChatInput;
