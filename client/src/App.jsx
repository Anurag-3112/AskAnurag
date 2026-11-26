import { useEffect, useState } from "react";
import {
  Brain,
  Code2,
  ExternalLink,
  FolderGit2,
  GraduationCap,
  MessageSquare,
  PanelLeft,
  Plus,
  Sparkles,
  Terminal,
  Trash2,
  User,
  X,
} from "lucide-react";

import Chat from "./components/Chat";
import { cancelPendingRequest, sendMessage } from "./services/api";
import "./App.css";

const STORAGE_KEY = "anuragai_conversations_v1";

const EXPLORE_TOPICS = [
  {
    label: "About Anurag",
    icon: User,
    prompt: "Introduce yourself and your background",
  },
  {
    label: "ReadyBuy 2.0",
    icon: FolderGit2,
    prompt: "Tell me about ReadyBuy and its backend architecture",
  },
  {
    label: "MediCare",
    icon: Code2,
    prompt: "Tell me about your MediCare healthcare project",
  },
  {
    label: "StudyWithMe",
    icon: GraduationCap,
    prompt: "What is StudyWithMe and how is it architected?",
  },
  {
    label: "GenAI & RAG",
    icon: Brain,
    prompt: "Tell me about your Generative AI and RAG experience",
  },
];

function loadSavedChats() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function createChatSession() {
  return {
    id: crypto.randomUUID(),
    title: "New chat",
    updatedAt: Date.now(),
    messages: [],
  };
}

function App() {
  const [chats, setChats] = useState(() => {
    const saved = loadSavedChats();
    return saved.length > 0 ? saved : [createChatSession()];
  });
  const [activeChatId, setActiveChatId] = useState(() => {
    const saved = loadSavedChats();
    return saved.length > 0 ? saved[0].id : null;
  });
  const [loading, setLoading] = useState(false);
  const [developerMode, setDeveloperMode] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(() =>
    typeof window !== "undefined" ? window.innerWidth > 900 : true
  );

  // Ensure activeChatId always points to an existing session.
  const activeChat =
    chats.find((chat) => chat.id === activeChatId) || chats[0];

  useEffect(() => {
    if (!activeChatId && chats[0]) {
      setActiveChatId(chats[0].id);
    }
  }, [activeChatId, chats]);

  useEffect(() => {
    try {
      const nonEmpty = chats
        .filter((chat) => chat.messages.length > 0)
        .slice(0, 20);
      localStorage.setItem(STORAGE_KEY, JSON.stringify(nonEmpty));
    } catch {
      // Ignore storage quota or private-mode restrictions.
    }
  }, [chats]);

  useEffect(() => {
    const handleKeyDown = (event) => {
      if (
        event.key === "Escape" &&
        sidebarOpen &&
        window.innerWidth <= 900
      ) {
        setSidebarOpen(false);
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [sidebarOpen]);

  const closeSidebarOnMobile = () => {
    if (typeof window !== "undefined" && window.innerWidth <= 900) {
      setSidebarOpen(false);
    }
  };

  const handleNewChat = () => {
    cancelPendingRequest();
    setLoading(false);

    if (activeChat && activeChat.messages.length === 0) {
      closeSidebarOnMobile();
      return;
    }

    const fresh = createChatSession();
    setChats((prev) => [fresh, ...prev]);
    setActiveChatId(fresh.id);
    closeSidebarOnMobile();
  };

  const handleSelectChat = (chatId) => {
    if (chatId === activeChat?.id) {
      closeSidebarOnMobile();
      return;
    }
    cancelPendingRequest();
    setLoading(false);
    setActiveChatId(chatId);
    closeSidebarOnMobile();
  };

  const handleDeleteChat = (event, chatId) => {
    event.stopPropagation();
    if (chatId === activeChat?.id) {
      cancelPendingRequest();
      setLoading(false);
    }
    setChats((prev) => {
      const remaining = prev.filter((chat) => chat.id !== chatId);
      if (remaining.length === 0) {
        const fresh = createChatSession();
        setActiveChatId(fresh.id);
        return [fresh];
      }
      if (chatId === activeChatId) {
        setActiveChatId(remaining[0].id);
      }
      return remaining;
    });
  };

  const handleSend = async (text) => {
    const trimmed = text.trim();
    if (!trimmed || loading || !activeChat) return;

    const targetChatId = activeChat.id;
    const userMessage = {
      id: crypto.randomUUID(),
      role: "user",
      content: trimmed,
      timestamp: new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit",
      }),
    };

    setChats((prev) =>
      prev.map((chat) => {
        if (chat.id !== targetChatId) return chat;
        const isFirst = chat.messages.length === 0;
        const title = isFirst
          ? trimmed.length > 42
            ? `${trimmed.slice(0, 42)}…`
            : trimmed
          : chat.title;
        return {
          ...chat,
          title,
          updatedAt: Date.now(),
          messages: [...chat.messages, userMessage],
        };
      })
    );

    setLoading(true);
    closeSidebarOnMobile();

    try {
      const response = await sendMessage(trimmed, developerMode);
      if (!response) return;

      const aiMessage = {
        id: crypto.randomUUID(),
        role: "assistant",
        content: response.answer,
        sources: response.sources || [],
        debug: response.debug || null,
        timestamp: new Date().toLocaleTimeString([], {
          hour: "2-digit",
          minute: "2-digit",
        }),
      };

      setChats((prev) =>
        prev.map((chat) =>
          chat.id === targetChatId
            ? {
              ...chat,
              updatedAt: Date.now(),
              messages: [...chat.messages, aiMessage],
            }
            : chat
        )
      );
    } catch (error) {
      console.error(error);
      const errorMessage = {
        id: crypto.randomUUID(),
        role: "assistant",
        content:
          error.message ||
          "I couldn't process that request. Please try again.",
        error: true,
        timestamp: new Date().toLocaleTimeString([], {
          hour: "2-digit",
          minute: "2-digit",
        }),
      };

      setChats((prev) =>
        prev.map((chat) =>
          chat.id === targetChatId
            ? {
              ...chat,
              updatedAt: Date.now(),
              messages: [...chat.messages, errorMessage],
            }
            : chat
        )
      );
    } finally {
      setLoading(false);
    }
  };

  const recentChats = chats.filter((chat) => chat.messages.length > 0);

  return (
    <div className={`workspace ${sidebarOpen ? "sidebar-open" : "sidebar-closed"}`}>
      {sidebarOpen && (
        <div
          className="sidebar-backdrop"
          onClick={() => setSidebarOpen(false)}
          aria-hidden="true"
        />
      )}

      <aside className="sidebar" aria-label="Chat navigation">
        <div className="sidebar-top">
          <div className="sidebar-brand">
            <span className="brand-mark" aria-hidden="true">
              <img src="/1.png" alt="" width={34} height={34} />
            </span>
            <div className="brand-copy">
              <span className="brand-name">AskAnurag</span>
              <span className="brand-tag">Portfolio Intelligence</span>
            </div>
            <button
              type="button"
              className="icon-button mobile-close"
              onClick={() => setSidebarOpen(false)}
              aria-label="Close sidebar"
            >
              <X size={18} aria-hidden="true" />
            </button>
          </div>

          <button
            type="button"
            className="new-chat-button"
            onClick={handleNewChat}
          >
            <Plus size={16} aria-hidden="true" />
            <span>New chat</span>
          </button>
        </div>

        <div className="sidebar-scroll">
          <div className="sidebar-group">
            <p className="sidebar-label">Explore</p>
            <div className="sidebar-list">
              {EXPLORE_TOPICS.map((topic) => {
                const Icon = topic.icon;
                return (
                  <button
                    key={topic.label}
                    type="button"
                    className="sidebar-item"
                    disabled={loading}
                    onClick={() => handleSend(topic.prompt)}
                  >
                    <Icon size={15} aria-hidden="true" />
                    <span>{topic.label}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {recentChats.length > 0 && (
            <div className="sidebar-group">
              <p className="sidebar-label">Recent</p>
              <div className="sidebar-list">
                {recentChats.map((chat) => {
                  const isActive = chat.id === activeChat?.id;
                  return (
                    <div
                      key={chat.id}
                      className={`history-row ${isActive ? "active" : ""}`}
                    >
                      <button
                        type="button"
                        className="history-button"
                        onClick={() => handleSelectChat(chat.id)}
                      >
                        <MessageSquare size={14} aria-hidden="true" />
                        <span className="history-title">{chat.title}</span>
                      </button>
                      <button
                        type="button"
                        className="history-delete"
                        onClick={(e) => handleDeleteChat(e, chat.id)}
                        aria-label={`Delete ${chat.title}`}
                        title="Delete conversation"
                      >
                        <Trash2 size={13} aria-hidden="true" />
                      </button>
                    </div>
                  );
                })}
              </div>
            </div>
          )}
        </div>

        <div className="sidebar-footer">
          <button
            type="button"
            className={`dev-toggle ${developerMode ? "active" : ""}`}
            aria-pressed={developerMode}
            onClick={() => setDeveloperMode((prev) => !prev)}
          >
            <Terminal size={15} aria-hidden="true" />
            <span>Developer Mode</span>
            <span className="dev-pill">
              {developerMode ? "ON" : "OFF"}
            </span>
          </button>

          <a
            className="sidebar-external"
            href="https://github.com/Anurag-3112"
            target="_blank"
            rel="noreferrer"
          >
            <span>github.com/Anurag-3112</span>
            <ExternalLink size={13} aria-hidden="true" />
          </a>
        </div>
      </aside>

      <div className="workspace-main">
        <header className="topbar">
          <div className="topbar-left">
            <button
              type="button"
              className="icon-button"
              onClick={() => setSidebarOpen((prev) => !prev)}
              aria-label={sidebarOpen ? "Collapse sidebar" : "Open sidebar"}
              title={sidebarOpen ? "Collapse sidebar" : "Open sidebar"}
            >
              <PanelLeft size={18} aria-hidden="true" />
            </button>

            <div className="model-badge">
              {/* <span className="status-dot" aria-hidden="true" /> */}
              <span className="model-title">AskAnurag</span>
              <span className="model-sub">RAG • Gemini + Qdrant</span>
            </div>
          </div>

          <div className="topbar-actions">
            <button
              type="button"
              className={`topbar-chip ${developerMode ? "active" : ""}`}
              aria-pressed={developerMode}
              onClick={() => setDeveloperMode((prev) => !prev)}
            >
              <Terminal size={14} aria-hidden="true" />
              <span>Dev Mode</span>
            </button>

            <button
              type="button"
              className="topbar-chip"
              onClick={handleNewChat}
            >
              <Plus size={14} aria-hidden="true" />
              <span>New</span>
            </button>
          </div>
        </header>

        <main className="main-content">
          <Chat
            messages={activeChat?.messages || []}
            loading={loading}
            developerMode={developerMode}
            onSend={handleSend}
          />
        </main>
      </div>
    </div>
  );
}

export default App;
