self.addEventListener("push", (event: any) => {
  const data = event.data.json();
  event.waitUntil(
    (self as any).registration.showNotification(data.head, {
      body: data.body,
      data,
      icon: "/static/images/icons-192.png",
    })
  );
});

self.addEventListener("notificationclick", (event: any) => {
  event.notification.close();

  if (event.notification.data.url) {
    (self as any).clients.openWindow(event.notification.data.url);
  }
});

// DO NOT REMOVE THIS. Chrome needs this to treat the app as a PWA.
self.addEventListener("fetch", () => undefined);
