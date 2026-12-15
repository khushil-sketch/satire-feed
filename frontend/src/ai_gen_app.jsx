// REFERENCE VERSION, written by Claude at the user's request (2026-12-09).
// The user writes their own version in App.jsx without looking at this file.
// Nothing imports this file: main.jsx still loads App.jsx.
// To try it, change main.jsx to `import App from './ai_gen_app.jsx'`.
//
// Needs CORS added to main.py first, or every fetch fails in the browser.
//
// Covers the current milestone: fetch posts page by page, show one card per post
// (text or video), and a temporary "Load more" button. Infinite scroll comes later.

import { useState, useEffect } from 'react'

const API_URL = 'http://127.0.0.1:8000'

// One card. Gets a single post object (one item of the backend's "posts" list) as a prop.
function PostCard({ post }) {
  return (
    <article className="post-card">
      <p className="satire-label">Satire · {post.source}</p>

      {/* Video posts get the YouTube player; text posts don't */}
      {post.type === 'video' && (
        <iframe
          width="560"
          height="315"
          src={`https://www.youtube.com/embed/${post.video_id}`}
          title={post.title}
          allowFullScreen
        />
      )}

      <h2>{post.title}</h2>

      {/* body can be NULL in the database, so only show it if it exists */}
      {post.body && <p>{post.body}</p>}

      <a href={post.url} target="_blank" rel="noreferrer">
        View original
      </a>
    </article>
  )
}

function App() {
  // Same four variables the vanilla version kept with `let`
  const [posts, setPosts] = useState([])       // every post loaded so far
  const [page, setPage] = useState(1)          // which page to fetch
  const [hasMore, setHasMore] = useState(true) // does the backend have more?
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  // Runs after the first render, and again every time `page` changes
  useEffect(() => {
    // StrictMode runs effects twice in development. Without this flag,
    // page 1 would be fetched twice and every post would appear twice.
    let ignore = false

    setLoading(true)
    fetch(`${API_URL}/posts?page=${page}`)
      .then(response => response.json())
      .then(data => {
        if (ignore) return
        // Add the new page to the end, keeping the posts already loaded
        setPosts(oldPosts => oldPosts.concat(data.posts))
        setHasMore(data.has_more)
        setLoading(false)
      })
      .catch(() => {
        if (ignore) return
        setError('Could not load posts. Is the backend running?')
        setLoading(false)
      })

    // Cleanup: React calls this before running the effect again (or on unmount)
    return () => {
      ignore = true
    }
  }, [page])

  return (
    <main>
      <h1>satire feed</h1>

      {/* key lets React tell the cards apart, so it only adds the new ones */}
      {posts.map(post => (
        <PostCard key={post.id} post={post} />
      ))}

      {error && <p className="error">{error}</p>}

      {hasMore && (
        <button
          type="button"
          onClick={() => setPage(page + 1)}
          disabled={loading}
        >
          {loading ? 'Loading…' : 'Load more'}
        </button>
      )}
    </main>
  )
}

export default App
