# Front End Development Libraries (React, Redux, Bootstrap, jQuery)

This project showcases modern front-end development using the most popular JavaScript libraries and frameworks. It is designed for building interactive, responsive, and maintainable web applications.

## Capabilities
- Single Page Applications (SPA) with React
- State management with Redux
- Interactivity and DOM manipulation with jQuery
- Component-based UI with Bootstrap

## Suggested Projects
- **To-Do List**: A task manager built with React and state management using Redux or Context API.
- **Calculator**: A calculator app created with React and styled using Bootstrap components.
- **Weather or Cryptocurrency Dashboard**: A real-time dashboard that consumes a public API to display weather or cryptocurrency data, demonstrating integration and dynamic UI updates.

---

Perfect for learning, teaching, and demonstrating front-end development concepts. You can adapt and expand these projects to fit your own ideas and requirements.

## Security and verification

All external runtime assets use exact package versions, SRI digests, and
`crossorigin="anonymous"`. React and ReactDOM are pinned to `18.3.1`; Redux and
React-Redux remain on `4.2.1` and `8.1.3`. The page uses demo data and does not
send user input to a service.

Run the static asset-markup checks with:

```bash
python -m unittest discover -s tests -v
```

These checks verify URLs and integrity attributes only; they do not exercise
React rendering, user interactions, or browser console behavior.
