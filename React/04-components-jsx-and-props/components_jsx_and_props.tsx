import * as React from "react";

type TopicCardProps = {
  name: string;
  minutes: number;
  onReview: (topic: string) => void;
};

function TopicCard({
  name,
  minutes,
  onReview,
}: TopicCardProps): React.ReactNode {
  return (
    <article>
      <h2>{name}</h2>
      <p>{minutes} minutes studied</p>
      <button type="button" onClick={() => onReview(name)}>
        Review topic
      </button>
    </article>
  );
}

export function StudyDashboard(): React.ReactNode {
  function handleReview(topic: string) {
    window.alert(`Opening notes for ${topic}`);
  }

  return (
    <main>
      <h1>Today’s study topics</h1>
      <TopicCard name="React" minutes={45} onReview={handleReview} />
      <TopicCard name="TypeScript" minutes={30} onReview={handleReview} />
    </main>
  );
}
