use serde::{Deserialize, Serialize};
use std::fs;
use std::path::{Path, PathBuf};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct SaveConfig {
    pub dir: String,
    pub prefix: Option<String>,
    pub suffix: Option<String>,
    pub extension: String,
    pub versioned: bool,
    pub overwrite: bool,
}

impl Default for SaveConfig {
    fn default() -> Self {
        SaveConfig {
            dir: "output".to_string(),
            prefix: None,
            suffix: None,
            extension: "html".to_string(),
            versioned: true,
            overwrite: false,
        }
    }
}

pub struct Saver {
    config: SaveConfig,
    counter: u64,
}

impl Saver {
    pub fn new(config: SaveConfig) -> Result<Self, String> {
        let path = Path::new(&config.dir);
        if !path.exists() {
            fs::create_dir_all(path).map_err(|e| e.to_string())?;
        }
        Ok(Saver { config, counter: 0 })
    }

    pub fn save(&mut self, name: &str, content: &str) -> Result<PathBuf, String> {
        self.counter += 1;
        let base = if let Some(prefix) = &self.config.prefix {
            format!("{}{}", prefix, name)
        } else {
            name.to_string()
        };
        let name_with_suffix = if let Some(suffix) = &self.config.suffix {
            format!("{}{}", base, suffix)
        } else {
            base
        };
        let file_name = if self.config.versioned {
            format!("{}_{}.{}", name_with_suffix, self.counter, self.config.extension)
        } else {
            format!("{}.{}", name_with_suffix, self.config.extension)
        };
        let path = Path::new(&self.config.dir).join(&file_name);
        if path.exists() && !self.config.overwrite {
            return Err(format!("file already exists: {}", path.display()));
        }
        fs::write(&path, content).map_err(|e| e.to_string())?;
        Ok(path)
    }

    pub fn save_csv(&mut self, name: &str, content: &str) -> Result<PathBuf, String> {
        self.save(name, content)
    }
}