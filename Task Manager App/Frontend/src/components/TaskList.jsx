export default function TaskList({ tasks, deleteTask, toggleTask }) {
  return (
    <ul className="task-list">
      {tasks.map(task => (
        <li key={task.id} className={task.completed ? "completed" : ""}>
          <span onClick={() => toggleTask(task.id)}>
            {task.title}
          </span>
          <button className="delete-btn" onClick={() => deleteTask(task.id)}>X</button>
        </li>
      ))}
    </ul>
  );
}
