import AsyncStorage from "@react-native-async-storage/async-storage";

export const saveToken = (token) => AsyncStorage.setItem("token", token);
export const loadToken = () => AsyncStorage.getItem("token");
export const logOut = () => AsyncStorage.removeItem("token");
