import { useState } from "react";

export default function TaskForm({ addTask }) {
  const [title, setTitle] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!title) return;
    addTask({ title });
    setTitle("");
  };

  return (
    <form className="form" onSubmit={handleSubmit}>
      <input 
        type="text" 
        placeholder="Enter task"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
      />
      <button>Add Task</button>
    </form>
  );
}
