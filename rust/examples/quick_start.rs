use crawlora_cricinfo::{Client, CricinfoTeamsParams, ModelCricinfoTeamsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.cricinfo.teams(Default::default()).await?;
    let data: ModelCricinfoTeamsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
