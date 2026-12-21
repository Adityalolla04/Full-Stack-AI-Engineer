# HTML, CSS, and Accessibility

[Back to React](../README.md) · [Example](html_css_and_accessibility.tsx)

## Start with the browser

HTML gives content meaning and structure, CSS controls its presentation, and accessibility makes the interface usable by people with different devices and abilities. Semantic elements such as headings, navigation, forms, and buttons communicate purpose to browsers, assistive technologies, and automated tests. A real button already supports keyboard activation and focus behavior; a generic container does not acquire those behaviors merely because it looks clickable.

CSS builds on that structure. The box model explains how content, padding, borders, and margins affect dimensions. Flexbox is useful for arranging items along one axis, while grid is often clearer for two-dimensional layouts. Responsive styles adapt the same content to available space. Visible focus, sufficient contrast, readable text, and a sensible heading order are part of the interface, not final decoration.

## Making deliberate choices

Begin with the semantic element that matches the user's action, then style it. Associate every form control with a visible label, make keyboard order match the visual flow, and provide a focus indicator that remains easy to see. Use ARIA only when native HTML cannot express the needed meaning; extra attributes cannot repair incorrect structure. Native controls provide accessible behavior with little work, while custom controls can offer a tailored appearance but require more keyboard, focus, and assistive-technology testing. Responsive layouts also involve trade-offs: a compact screen may need rearrangement, but should not hide essential controls or force horizontal scrolling.

A common mistake is using a clickable, unlabeled container where a button or link belongs. Other problems include removing outlines without replacing them, relying on color alone to communicate an error, and designing only for a wide mouse-driven screen.

## A study-session form

Imagine a planner where someone chooses a topic, enters a duration, and starts a session. Semantic form controls let the person navigate and submit with a keyboard; clear labels explain each value; and a nearby message can describe an invalid duration without relying on color alone. A narrow layout should keep the fields and primary action readable without changing their meaning.

## Practice

Sketch the page structure and identify the correct elements for its navigation, fields, and actions. Decide how labels, required values, errors, and keyboard focus will be communicated. Then plan a flexible layout for a narrow screen and a wide one, and review it with keyboard-only navigation, browser zoom, and a contrast check. Compare your choices with the adjacent example, then adapt its semantic form to your scenario and add responsive styling.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
