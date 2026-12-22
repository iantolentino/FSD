import { useCallback, useEffect, useState } from "react";
import { ActivityIndicator, FlatList, Pressable, Text } from "react-native";
import { api } from "./api";
import { markDelivered } from "./outbox";

export function StopList({ token }) {
  const [stops, setStops] = useState(null);
  const [error, setError] = useState(false);

  const load = useCallback(() => {
    setError(false);
    api("/stops/today", token).then(setStops).catch(() => setError(true));
  }, [token]);
  useEffect(load, [load]);

  async function deliver(stop) {
    await markDelivered(stop.id, stop.cashDue);
    setStops((all) => all.filter((other) => other.id !== stop.id));
  }

  if (error) return <Pressable accessibilityRole="button" onPress={load} style={{ padding: 24 }}><Text>Couldn't load your stops. Tap to try again.</Text></Pressable>;
  if (!stops) return <ActivityIndicator accessibilityLabel="Loading stops" />;
  return (
    <FlatList
      data={stops}
      keyExtractor={(stop) => String(stop.id)}
      ListEmptyComponent={<Text style={{ padding: 24 }}>No stops left today.</Text>}
      renderItem={({ item }) => (
        <Pressable accessibilityRole="button" onPress={() => deliver(item)} style={{ padding: 24 }}>
          <Text>{item.address}: mark as delivered</Text>
        </Pressable>
      )}
    />
  );
}
