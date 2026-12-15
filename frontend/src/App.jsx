import { useState, useEffect } from 'react'



const postsUrl = (appPage) => {return `http://127.0.0.1:8000/posts?page=${appPage}`}


function App() {
  const [posts, setPosts] = useState([])
  const [page, setPage] = useState(1)
  const [hasMore, setHasmore] = useState(true)

  useEffect(() => {
    let ignore = false
    fetch(postsUrl(page))
      .then(response => response.json()
      .then(data => {
        if (!ignore) {
          setPosts(old => old.concat(data.posts))
          setHasmore(data.has_more)
        }
        }))

    // Cleanup: React calls this before running the effect again, which marks
    // this run's answer as out of date, so the check above skips it
    return () => { ignore = true }
    }, [page])
  
  return ( 
    <main>
    <h1>Satire-feed</h1>
    <h3>Debug Lines:</h3>
    <p>Page : {page} </p>
    <p>Post List length: {posts.length} </p>
    <p>Has more? {hasMore ? "yes" : "no"} </p>
    <button onClick={() => {setPage(page + 1)}}>Load More</button>
    <p>Posts {posts.length > 0 ? posts[0].title : null} </p>
    </main>
  )


}



export default App

