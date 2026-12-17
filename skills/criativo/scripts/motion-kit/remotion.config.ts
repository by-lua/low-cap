import {Config} from "@remotion/cli/config";

Config.setEntryPoint("./src/index.ts");
// Regras da casa (skill criativo, pós-produção sem perda): PNG, yuv420p, bt709, CRF 14,
// uma thread e cache de vídeo pequeno para não estourar a RAM.
Config.setVideoImageFormat("png");
Config.setPixelFormat("yuv420p");
Config.setColorSpace("bt709");
Config.setCrf(14);
Config.setX264Preset("slow");
Config.setOverwriteOutput(true);
Config.setConcurrency(1);
Config.setOffthreadVideoCacheSizeInBytes(536870912);
