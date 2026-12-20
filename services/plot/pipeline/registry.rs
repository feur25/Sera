use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use std::fs;
use std::path::Path;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ScriptConfig {
    pub name: String,
    pub path: String,
    pub args: Vec<String>,
    pub enabled: bool,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PipelineConfig {
    pub scripts: Vec<ScriptConfig>,
}

impl Default for PipelineConfig {
    fn default() -> Self {
        PipelineConfig {
            scripts: Vec::new(),
        }
    }
}

pub struct ScriptRegistry {
    configs: HashMap<String, ScriptConfig>,
}

impl ScriptRegistry {
    pub fn new() -> Self {
        ScriptRegistry {
            configs: HashMap::new(),
        }
    }

    pub fn load(&mut self, path: &str) -> Result<(), String> {
        let content = fs::read_to_string(path).map_err(|e| e.to_string())?;
        let config: PipelineConfig = serde_json::from_str(&content).map_err(|e| e.to_string())?;
        for script in config.scripts {
            self.configs.insert(script.name.clone(), script);
        }
        Ok(())
    }

    pub fn get(&self, name: &str) -> Option<&ScriptConfig> {
        self.configs.get(name)
    }

    pub fn run(&self, name: &str, data: &str) -> Result<String, String> {
        let script = self.get(name).ok_or_else(|| format!("script not found: {}", name))?;
        if !script.enabled {
            return Err(format!("script disabled: {}", name));
        }
        let path = Path::new(&script.path);
        if !path.exists() {
            return Err(format!("script not found: {}", script.path));
        }
        let output = std::process::Command::new(&script.path)
            .args(&script.args)
            .input(data)
            .output().map_err(|e| e.to_string())?;
        if !output.status.success() {
            return Err(format!("script failed: {}", String::from_utf8_lossy(&output.stderr))));
        }
        Ok(String::from_utf8_lossy(&output.stdout).to_string())
    }
}
