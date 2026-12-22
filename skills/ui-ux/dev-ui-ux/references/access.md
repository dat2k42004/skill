# Accessibility checks

- Traverse the entire task with keyboard input. Check focus visibility, order, dialog containment, escape and return focus.
- Verify accessible names, meaningful headings, announced errors and asynchronous status, contrast and reflow at zoom.
- Record what was tested manually and with tools. A passing automated scan alone leaves manual criteria open.

Keyboard example: Tab to Review, Enter opens the modal and focuses Amount. Tab through Save and Cancel, wrap to Amount and reverse with Shift+Tab. Submit an invalid value. Expect focus on Amount with an associated error announced once. Correct and save or Escape to cancel. Expect focus back on Review or a logical successor if removed. Repeat at 200% zoom and check visible focus, reflow and reachable controls. Log expected versus observed sequence, actual announcement, clipping and any manual checks still pending.
