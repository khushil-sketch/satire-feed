import { useState, useEffect, useRef } from 'react'

const postsUrl = (appPage) => {return `http://127.0.0.1:8000/posts?page=${appPage}`}

// Readable names for the RSS sources. YouTube posts use their channel name as-is.
const SOURCE_NAMES = {
  clickhole: 'ClickHole',
  reductress: 'Reductress',
  hard_times: 'The Hard Times',
  betoota: 'The Betoota Advocate',
  the_onion: 'The Onion',
}

// RSS bodies arrive as HTML from the feeds. DOMParser reads the HTML without running
// anything in it, and textContent keeps only the words, so tags never reach the page.
function htmlToText(html) {
  const doc = new DOMParser().parseFromString(html, 'text/html')
  return doc.body.textContent.trim()
}

// One card. `post` is one item from the backend's "posts" list.
function PostCard({ post }) {
  const isVideo = post.type === 'video'
  const sourceName = SOURCE_NAMES[post.source] || post.source
  const date = post.published_at ? new Date(post.published_at).toLocaleDateString() : null
  const text = !isVideo && post.body ? htmlToText(post.body) : null

  return (
    <article className="post-card">
      <header className="post-header">
        <span className="satire-label">Satire</span>
        <span className="post-source">{sourceName}</span>
        {date && <span className="post-date">{date}</span>}
      </header>

      {isVideo && (
        <div className="video-frame">
          <iframe
            src={`https://www.youtube.com/embed/${post.video_id}`}
            title={post.title}
            loading="lazy"
            allowFullScreen
          />
        </div>
      )}

      <h2 className="post-title">{post.title}</h2>

      {text && <p className="post-body">{text}</p>}

      <a className="post-link" href={post.url} target="_blank" rel="noreferrer">
        {isVideo ? 'Watch on YouTube' : 'Read the full article'}
      </a>
    </article>
  )
}

function App() {
  const [posts, setPosts] = useState([])
  const [page, setPage] = useState(1)
  const [hasMore, setHasMore] = useState(true)
  // Starts true: page 1 is loading from the very first draw, so the scroll
  // sentinel below isn't drawn until page 1 has arrived
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // An invisible marker at the bottom of the feed. When it scrolls into view, load the next page.
  const sentinelRef = useRef(null)

  // Fetch one page whenever `page` changes. `loading` is already true at this point:
  // it starts true for page 1, and the scroll trigger below sets it for later pages.
  useEffect(() => {
    let ignore = false
    fetch(postsUrl(page))
      .then(response => {
        // fetch only fails by itself if the network fails; a 500 from the backend still "succeeds"
        if (!response.ok) throw new Error(`Server answered ${response.status}`)
        return response.json()
      })
      .then(data => {
        if (!ignore) {
          setPosts(old => old.concat(data.posts))
          setHasMore(data.has_more)
          setLoading(false)
        }
      })
      .catch(() => {
        if (!ignore) {
          setError('Could not load posts. Is the backend running?')
          setLoading(false)
        }
      })

    // Cleanup: React calls this before running the effect again, which marks
    // this run's answer as out of date, so the checks above skip it
    return () => { ignore = true }
  }, [page])

  // Infinite scroll: watch the sentinel, and ask for the next page when it becomes visible.
  // The sentinel only exists while there's more to load and nothing is loading or broken,
  // so this effect re-runs (and re-checks) every time those change.
  useEffect(() => {
    const sentinel = sentinelRef.current
    if (!sentinel) return

    const observer = new IntersectionObserver(
      entries => {
        if (entries[0].isIntersecting) {
          setLoading(true)      // removes the sentinel, so it can't fire again mid-load
          setPage(p => p + 1)   // the fetch effect above then loads that page
        }
      },
      { rootMargin: '600px' }  // start loading a bit before the bottom is actually reached
    )
    observer.observe(sentinel)

    return () => observer.disconnect()
  }, [hasMore, loading, error])

  return (
    <main className="feed">
      <h1 className="feed-title">satire feed</h1>

      {posts.map(post => (
        <PostCard key={post.id} post={post} />
      ))}

      {loading && <p className="feed-status">Loading…</p>}
      {error && <p className="feed-status feed-error">{error}</p>}
      {!hasMore && <p className="feed-status">You've reached the end.</p>}

      {hasMore && !loading && !error && <div ref={sentinelRef} className="sentinel" />}
    </main>
  )
}

export default App
