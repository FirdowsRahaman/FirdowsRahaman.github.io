(function () {
  if (window.__frAnalyticsInit) return;
  window.__frAnalyticsInit = true;

  var host = window.location.hostname;
  if (host === "localhost" || host === "127.0.0.1" || window.location.protocol === "file:") {
    return;
  }

  window.posthog = window.posthog || [];
  var s = document.createElement("script");
  s.type = "text/javascript";
  s.async = true;
  s.src = "https://eu-assets.i.posthog.com/static/array.js";
  s.onload = function () {
    if (window.posthog && typeof window.posthog.init === "function") {
      window.posthog.init("phc_n5jB393QERMtJvB8jV7WfNF2efLpBgNMPFYuDYtfxEKd", {
        api_host: "https://eu.i.posthog.com",
        person_profiles: "identified_only",
        persistence: "memory"
      });
    }
  };
  var x = document.getElementsByTagName("script")[0];
  if (x && x.parentNode) {
    x.parentNode.insertBefore(s, x);
  } else if (document.head) {
    document.head.appendChild(s);
  }
})();
