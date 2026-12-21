import { useEffect, useRef, useState } from "react";

function useWindowWidth() {
  const [width, setWidth] = useState(0);

  useEffect(() => {
    function updateWidth() {
      setWidth(window.innerWidth);
    }

    updateWidth();
    window.addEventListener("resize", updateWidth);
    return () => window.removeEventListener("resize", updateWidth);
  }, []);

  return width;
}

export function SearchPanel() {
  const width = useWindowWidth();
  const searchInput = useRef<HTMLInputElement>(null);

  return (
    <section>
      <h2>Find a topic</h2>
      <p>Viewport width: {width}px</p>
      <label htmlFor="topic-search">Search topics</label>
      <input id="topic-search" ref={searchInput} />
      <button type="button" onClick={() => searchInput.current?.focus()}>
        Focus search
      </button>
    </section>
  );
}
