function MessageBubble({ message }) {

  return (

    <div
      className={
        message.role === "user"
          ? "user-message"
          : "assistant-message"
      }
    >

      <strong>

        {
          message.role === "user"
            ? "You"
            : "AI"
        }

      </strong>

      <p>
        {message.text}
      </p>

      {
        message.context && (

          <details>

            <summary>
              Retrieved Context
            </summary>

            <pre>
              {message.context}
            </pre>

          </details>
        )
      }

    </div>
  );
}

export default MessageBubble;