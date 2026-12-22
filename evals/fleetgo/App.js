import { useEffect, useState } from "react";
import { ActivityIndicator, Linking, SafeAreaView } from "react-native";
import { WebView } from "react-native-webview";
import { loadToken } from "./src/session";
import { StopList } from "./src/StopList";
import { sendWaiting } from "./src/outbox";

export default function App() {
  const [token, setToken] = useState();
  const [page, setPage] = useState(null);

  useEffect(() => {
    loadToken().then(setToken);
    const open = ({ url }) => {
      const target = new URL(url).searchParams.get("open");
      if (target) setPage(target);
    };
    Linking.getInitialURL().then((url) => url && open({ url }));
    const listener = Linking.addEventListener("url", open);
    const timer = setInterval(sendWaiting, 30_000);
    return () => {
      listener.remove();
      clearInterval(timer);
    };
  }, []);

  if (token === undefined) return <ActivityIndicator accessibilityLabel="Loading" />;
  if (page) return <WebView source={{ uri: page, headers: { Authorization: `Bearer ${token}` } }} />;
  return (
    <SafeAreaView style={{ flex: 1 }}>
      <StopList token={token} />
    </SafeAreaView>
  );
}
