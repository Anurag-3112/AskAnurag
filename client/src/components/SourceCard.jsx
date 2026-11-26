import {
    BookOpen,
    ChevronRight,
    FileText,
    FolderKanban,
    Layers,
    Star,
    User,
} from "lucide-react";

function SourceCard({ source = {}, compact = false }) {
    const similarity =
        typeof source.score === "number"
            ? `${(source.score * 100).toFixed(1)}%`
            : null;

    return (
        <details
            className={
                compact
                    ? "source-card source-card--compact"
                    : "source-card"
            }
        >

            <summary className="source-summary">

                <div className="source-header">

                    <ChevronRight
                        size={compact ? 13 : 15}
                        className="source-chevron"
                        aria-hidden="true"
                    />

                    <FileText
                        size={compact ? 13 : 16}
                        aria-hidden="true"
                    />

                    <span className="source-name">
                        {source.document_title ||
                            source.source ||
                            "Knowledge Base"}
                    </span>

                </div>

                {similarity && (
                    <span className="source-score">
                        <Star
                            size={compact ? 12 : 14}
                            aria-hidden="true"
                        />
                        {similarity}
                    </span>
                )}

            </summary>

            <div className="source-body">

                {source.project && (
                    <div className="metadata-row">
                        <FolderKanban size={14} />
                        <strong>Project</strong>
                        <span>{source.project}</span>
                    </div>
                )}

                {source.section && (
                    <div className="metadata-row">
                        <BookOpen size={14} />
                        <strong>Section</strong>
                        <span>{source.section}</span>
                    </div>
                )}

                {source.parent_section && (
                    <div className="metadata-row">
                        <BookOpen size={14} />
                        <strong>Parent Section</strong>
                        <span>{source.parent_section}</span>
                    </div>
                )}

                {source.document_type && (
                    <div className="metadata-row">
                        <Layers size={14} />
                        <strong>Type</strong>
                        <span>{source.document_type}</span>
                    </div>
                )}

                {source.owner && (
                    <div className="metadata-row">
                        <User size={14} />
                        <strong>Owner</strong>
                        <span>{source.owner}</span>
                    </div>
                )}

                {source.page && (
                    <div className="metadata-row">
                        <strong>Page</strong>
                        <span>{source.page}</span>
                    </div>
                )}

                {typeof source.chunk_index === "number" && (
                    <div className="metadata-row">
                        <strong>Chunk</strong>
                        <span>#{source.chunk_index}</span>
                    </div>
                )}

                {source.excerpt && (
                    <div className="source-excerpt">
                        <strong>Excerpt</strong>
                        <p>{source.excerpt}</p>
                    </div>
                )}

            </div>

        </details>
    );
}

export default SourceCard;