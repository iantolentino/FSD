import AsyncStorage from "@react-native-async-storage/async-storage";
import { api } from "./api";
import { loadToken } from "./session";

export async function markDelivered(stopId, cashCollected) {
  const waiting = JSON.parse((await AsyncStorage.getItem("outbox")) ?? "[]");
  waiting.push({ stopId, cashCollected });
  await AsyncStorage.setItem("outbox", JSON.stringify(waiting));
}

export async function sendWaiting() {
  const waiting = JSON.parse((await AsyncStorage.getItem("outbox")) ?? "[]");
  if (!waiting.length) return;
  const token = await loadToken();
  try {
    for (const delivery of waiting) {
      await api(`/stops/${delivery.stopId}/cash-payments`, token, { method: "POST", body: JSON.stringify({ amount: delivery.cashCollected }) });
    }
  } catch (error) {
    console.warn("Will try again", error.message);
    return;
  }
  await AsyncStorage.setItem("outbox", "[]");
}
