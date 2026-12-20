import powerbi from "powerbi-visuals-api";
import "./../style/visual.less";
import VisualConstructorOptions = powerbi.extensibility.visual.VisualConstructorOptions;
import VisualUpdateOptions = powerbi.extensibility.visual.VisualUpdateOptions;
import IVisual = powerbi.extensibility.visual.IVisual;
declare global {
    interface Window {
        SeraplotWASM?: any;
    }
}
export declare class Visual implements IVisual {
    private events;
    private target;
    private iframe;
    private statusEl;
    private formattingSettings;
    private formattingSettingsService;
    private lastBlobUrl;
    constructor(options: VisualConstructorOptions);
    update(options: VisualUpdateOptions): void;
    private showStatus;
    private renderHtml;
    getFormattingModel(): powerbi.visuals.FormattingModel;
}
