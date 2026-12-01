import { definePlugin } from "@decky/api";
import { getConfig, rebootToAndroid } from "./backend";
import { Content } from "./Content";

export default definePlugin(() => {
  const win = window as any;
  win.__holodorRebootToAndroid = rebootToAndroid;
  getConfig()
    .then((cfg) => {
      win.__holodorCanBootAndroid = Boolean(cfg?.canBootAndroid);
    })
    .catch(() => {});

  return {
    name: "Holodor Control",
    content: <Content />,
    icon: <div style={{ fontWeight: 700 }}>H</div>,
    alwaysRender: true,
    onDismount() {
      delete win.__holodorCanBootAndroid;
      delete win.__holodorRebootToAndroid;
    },
  };
});
