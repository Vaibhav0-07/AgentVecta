from typing import List
import logfire



def chunk_texts(text: str, chunk_size: int = 1500) -> List[str]:
    with logfire.span("✂️ Text Chunking", text_lenght=len(text)):
        if not text.strip():
            return []

        paragraph = text.split("\n\n")
        chunks = []
        current_chunk = ""

        for p in paragraph:
            if len(current_chunk) + len(p) < chunk_size:
                current_chunk += p + "\n\n"
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = p + "\n\n"

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        valid_chunks = [c for c in chunks if c.strip()]
        logfire.info(f"✅ Generated {len(valid_chunks)} chunks")
        return valid_chunks
                