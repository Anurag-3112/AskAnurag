import {
    Activity,
    Brain,
    Clock,
    Database,
    FileSearch,
    Layers,
} from "lucide-react";

function DeveloperPanel({
    debug = {},
    sources = [],
}) {
    return (
        <section className="developer-panel">

            <header className="developer-panel-header">

                <Brain size={18} />

                <h3>Developer Mode</h3>

            </header>

            <div className="debug-grid">

                <div className="debug-card">
                    <Activity size={16} />
                    <div>
                        <strong>Query</strong>
                        <p>{debug.query || "—"}</p>
                    </div>
                </div>

                <div className="debug-card">
                    <Brain size={16} />
                    <div>
                        <strong>Embedding Model</strong>
                        <p>{debug.embedding_model || "—"}</p>
                    </div>
                </div>

                <div className="debug-card">
                    <Database size={16} />
                    <div>
                        <strong>Vector Database</strong>
                        <p>{debug.vector_db || "—"}</p>
                    </div>
                </div>

                <div className="debug-card">
                    <Layers size={16} />
                    <div>
                        <strong>Generation Model</strong>
                        <p>{debug.generation_model || "—"}</p>
                    </div>
                </div>

                <div className="debug-card">
                    <FileSearch size={16} />
                    <div>
                        <strong>Top-K</strong>
                        <p>{debug.top_k ?? "—"}</p>
                    </div>
                </div>

                <div className="debug-card">
                    <Clock size={16} />
                    <div>
                        <strong>Latency</strong>
                        <p>
                            {debug.latency_ms
                                ? `${debug.latency_ms.total} ms (retrieval ${debug.latency_ms.retrieval} ms, gen ${debug.latency_ms.generation} ms)`
                                : debug.latency_seconds
                                    ? `${debug.latency_seconds}s`
                                    : "—"}
                        </p>
                    </div>
                </div>

            </div>

            <div className="retrieval-section">

                <h4>Retrieved Chunks</h4>

                {sources.length === 0 ? (

                    <p className="empty-state">
                        No chunks retrieved.
                    </p>

                ) : (

                    <div className="retrieved-list">

                        {sources.map((source, index) => (

                            <div
                                key={`${source.source}-${index}`}
                                className="retrieved-source"
                            >

                                <div className="retrieved-header">

                                    <strong>
                                        #{index + 1}
                                    </strong>

                                    <span>
                                        {source.document_title ||
                                            source.project ||
                                            source.source ||
                                            "Knowledge Base"}
                                    </span>

                                </div>

                                <div className="retrieved-meta">

                                    {source.project && (
                                        <span>
                                            <strong>Project:</strong>{" "}
                                            {source.project}
                                        </span>
                                    )}

                                    {source.section && (
                                        <span>
                                            <strong>Section:</strong>{" "}
                                            {source.section}
                                        </span>
                                    )}

                                    {source.document_type && (
                                        <span>
                                            <strong>Type:</strong>{" "}
                                            {source.document_type}
                                        </span>
                                    )}

                                    {typeof source.score === "number" && (
                                        <span>
                                            <strong>Similarity:</strong>{" "}
                                            {(source.score * 100).toFixed(1)}%
                                        </span>
                                    )}

                                </div>

                                {source.excerpt && (
                                    <blockquote className="retrieved-excerpt">
                                        {source.excerpt}
                                    </blockquote>
                                )}

                            </div>

                        ))}

                    </div>

                )}

            </div>

        </section>
    );
}

export default DeveloperPanel;