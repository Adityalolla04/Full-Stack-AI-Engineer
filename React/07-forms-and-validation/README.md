# Forms and Validation

[Back to React](../README.md) · [Example](forms_and_validation.tsx)

## Collecting intent

A form gives users a familiar way to provide related information and submit it as one action. Labels, appropriate input types, and native browser behavior make fields easier to understand and operate. React can keep a field controlled by storing its value in state, or an uncontrolled field can keep its current value in the DOM until submission. Controlled fields are useful when the UI must respond as values change; uncontrolled fields can be simpler when the form only needs to read values at submission.

Validation helps users correct mistakes, but it has more than one boundary. Client-side checks provide fast feedback and can catch missing or malformed input before a request. The server must still enforce business rules and authorization because browser validation can be bypassed. A request can be pending, rejected, or succeed, so the form should communicate those outcomes and prevent accidental duplicate submissions while a save is in flight.

## Balancing feedback and complexity

Use native constraints where they match the form's rules, and add application-specific validation for rules such as a duration range or topic requirement. Explain an error in text, associate it with the relevant field, and move focus appropriately when submission fails. A controlled form offers immediate coordination among fields and dependent UI, but keeping every keystroke in several layers of state can make a simple form unnecessarily complex. Conversely, an uncontrolled form may be limiting when other controls depend on its current values.

A common mistake is treating client validation as a security boundary or forgetting the server's rejection path. Other pitfalls include losing entered values after an error, failing to show the pending state, and making errors visible only through color.

## Creating a study session

A session form might collect a topic, duration, and optional note. The duration may look valid in the browser yet violate a server-side rule. The user should receive a clear field-level explanation, retain their other entries, and be able to correct and submit again.

## Practice

Decide which fields the form needs and which should be controlled. Define validation rules and the language for each error, including a server rejection. Describe what the submit button and fields do while saving, how repeated submissions are prevented, and what happens after success. Compare those states with the adjacent example, then consider how a parent would provide a save operation and handle a server rejection.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
